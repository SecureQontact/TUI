import dataclasses

import typeguard
from typeguard import check_type


#dataclass_instance the obj to check
#dataclasses.fields(dataclass_instance) return all fields declared in class
#each field have name and type
#check_type(value, expected_type): raise TypeCheckError if type no match
# forward_ref_policy -> what will do with type not found like ('menu')
# typecheck_fail_callback -> which exception throw ? (default TypeCheckError)
# collection_check_strategy -> how manu element from list or map check
def validate_dataclass(dataclass_instance):
    for field in dataclasses.fields(dataclass_instance):
        check_type(
            value=getattr(dataclass_instance, field.name),
            expected_type=field.type,
            forward_ref_policy=typeguard.config.forward_ref_policy,
            typecheck_fail_callback=typeguard.config.typecheck_fail_callback,
            collection_check_strategy=typeguard.config.collection_check_strategy
        )