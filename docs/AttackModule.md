# AttackModule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the attack module | [optional] [readonly] 
**module_config_id** | **str** | The ID of the configuration for the attack module | 
**enabled** | **bool** | A flag to indicate if this module should be enabled | [optional] 
**parameter_locations** | **List[str]** | The list of parameter locations for this attack module | [optional] 
**severity** | **str** | The severity that should be used for this attack module | 
**max_findings** | **int** | The maximum findings per attack module | 

## Example

```python
from appsecapi.models.attack_module import AttackModule

# TODO update the JSON string below
json = "{}"
# create an instance of AttackModule from a JSON string
attack_module_instance = AttackModule.from_json(json)
# print the JSON string representation of the object
print(AttackModule.to_json())

# convert the object into a dict
attack_module_dict = attack_module_instance.to_dict()
# create an instance of AttackModule from a dict
attack_module_from_dict = AttackModule.from_dict(attack_module_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


