import re
from dataclasses import dataclass, field, InitVar
from typing import Callable, List, Dict, Any
from valid8 import validate, ValidationError

from qontact_tui.validation.dataclasses import validate_dataclass



@dataclass(frozen=True, order=True)
class Description:
    value: str

    def __post_init__(self):
        validate_dataclass(self)
        cleaned = self.value.strip() #remove leading and trailing whitespace
        validate('description',
                 cleaned,
                 min_len=1,
                 max_len=1000,
                 custom=lambda v: re.fullmatch(r'[0-9A-Za-z ;.,_-]*', v) is not None
        )
        object.__setattr__(self, 'value',cleaned)

    def __str__(self) -> str:
        return f'{self.value}'


@dataclass(frozen=True, order=True)
class Key:
    value : str
    def __post_init__(self):
        validate_dataclass(self)
        cleaned=self.value.strip()
        validate('key',
                 cleaned,
                 min_len=1,
                 max_len=10,
                 custom=lambda v: re.fullmatch(r'[A-Za-z0-9-_]+',v) is not None
                 )
        object.__setattr__(self, 'value',cleaned)

    def __str__(self) -> str:
        return f'{self.value}'



@dataclass(frozen=True)
class Entry:
    key : Key
    description : Description
    on_selected: Callable[[], None] = field(default=lambda: None)
    is_exit : bool = field(default=False)

    def __post_init__(self):
        validate_dataclass(self)

    @staticmethod
    def create(key:str, description:str, on_selected:Callable[[], None]=lambda: None, is_exit:bool=False) -> 'Entry':
        return Entry(Key(key), Description(description), on_selected, is_exit)





@dataclass(frozen=True)
class Menu:
    description: Description
    create_key: InitVar[Any] = field(default=None)
    #init false -> parameter no inside the constractor , repr=false don't print this value
    __entries: List[Entry] = field(default_factory=list,init=False,repr=False)
    __key2entry: Dict[Key,Entry] = field(default_factory=dict,init=False,repr=False)

    # noinspection PyDataclass
    def __post_init__(self, create_key: Any):

        if not Menu.Builder.is_valid_key(create_key):
            raise ValueError('key must be valid')

        validate_dataclass(self)

    def run(self):
        while True:
            self._print_menu()
            is_exit=self._select_from_input()
            if is_exit:
                return


    def _add_entry(self,entry:Entry,create_key: Any):
        if not Menu.Builder.is_valid_key(create_key):
            raise ValueError('key must be valid')
        if entry.key in self.__key2entry:
            raise ValueError('key already exists')
        self.__key2entry[entry.key]=entry
        self.__entries.append(entry)


    def _select_from_input(self):
        try:
            line=input('? ')
            key=Key(line)
            entry=self.__key2entry[key]
        except (ValidationError, KeyError):
            print("Invalid Selection Pls Try Again")
            return
        entry.on_selected()
        return entry.is_exit



    def _print_menu(self):
        length = len(self.description.value)
        base = '***'
        print(base + '*' * length + base)
        print(base + self.description.value + base),
        print(base + '*' * length + base)
        for entry in self.__entries:
            print(f'{entry.key}:\t{entry.description}')

    #check if at least one element have set is_exit ( in order to quit menu)
    def _has_exit(self) -> bool:
        for entry in self.__entries:
            if entry.is_exit:
                return True
        return False


    class Builder:

        __create_key=object()

        def __init__(self,description:Description):
            self.__menu=Menu(description,create_key=self.__create_key)

        def with_entry(self,entry:Entry):
            if self.__menu is None:
                raise ValueError('builder already used')
            self.__menu._add_entry(entry,self.__create_key)
            return self

        def build(self):
            if self.__menu is None:
                raise ValueError('builder already used')
            if not self.__menu._has_exit():
                raise ValueError('menu must have an exit entry')
            #don't leak the instance
            menu=self.__menu
            self.__menu= None
            return menu

        @staticmethod
        def is_valid_key(key:Any) -> bool:
            return key == Menu.Builder.__create_key

