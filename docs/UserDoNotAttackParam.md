# UserDoNotAttackParam


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parameter_name** | **str** |  | [optional] 
**match_criteria** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.user_do_not_attack_param import UserDoNotAttackParam

# TODO update the JSON string below
json = "{}"
# create an instance of UserDoNotAttackParam from a JSON string
user_do_not_attack_param_instance = UserDoNotAttackParam.from_json(json)
# print the JSON string representation of the object
print(UserDoNotAttackParam.to_json())

# convert the object into a dict
user_do_not_attack_param_dict = user_do_not_attack_param_instance.to_dict()
# create an instance of UserDoNotAttackParam from a dict
user_do_not_attack_param_from_dict = UserDoNotAttackParam.from_dict(user_do_not_attack_param_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


