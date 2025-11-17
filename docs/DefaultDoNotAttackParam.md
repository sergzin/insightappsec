# DefaultDoNotAttackParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parameter_name** | **str** |  | [optional] 
**match_criteria** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.default_do_not_attack_param import DefaultDoNotAttackParam

# TODO update the JSON string below
json = "{}"
# create an instance of DefaultDoNotAttackParam from a JSON string
default_do_not_attack_param_instance = DefaultDoNotAttackParam.from_json(json)
# print the JSON string representation of the object
print(DefaultDoNotAttackParam.to_json())

# convert the object into a dict
default_do_not_attack_param_dict = default_do_not_attack_param_instance.to_dict()
# create an instance of DefaultDoNotAttackParam from a dict
default_do_not_attack_param_from_dict = DefaultDoNotAttackParam.from_dict(default_do_not_attack_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


