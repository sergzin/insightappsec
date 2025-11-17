# AttackTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the attack template | [optional] [readonly] 
**name** | **str** | The name of the attack template | 
**description** | **str** | The description of the attack template | [optional] 
**system_defined** | **bool** | A read-only flag that indicates if the Attack Template is system-defined (immutable)  | [optional] [readonly] 
**browser_encoding_enabled** | **bool** | A flag that is used to enforce browser encoding on all attacks | [optional] 
**attack_prioritization** | **str** | The Attack Prioritization type | [optional] 
**advanced_attacks_enabled** | **bool** | A flag to enable advanced Attacks | [optional] 
**false_positive_regex** | **str** | Regex used to indicate a false positive | [optional] 

## Example

```python
from appsecapi.models.attack_template import AttackTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of AttackTemplate from a JSON string
attack_template_instance = AttackTemplate.from_json(json)
# print the JSON string representation of the object
print(AttackTemplate.to_json())

# convert the object into a dict
attack_template_dict = attack_template_instance.to_dict()
# create an instance of AttackTemplate from a dict
attack_template_from_dict = AttackTemplate.from_dict(attack_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


