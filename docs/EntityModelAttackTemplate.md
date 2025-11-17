# EntityModelAttackTemplate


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
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_attack_template import EntityModelAttackTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelAttackTemplate from a JSON string
entity_model_attack_template_instance = EntityModelAttackTemplate.from_json(json)
# print the JSON string representation of the object
print(EntityModelAttackTemplate.to_json())

# convert the object into a dict
entity_model_attack_template_dict = entity_model_attack_template_instance.to_dict()
# create an instance of EntityModelAttackTemplate from a dict
entity_model_attack_template_from_dict = EntityModelAttackTemplate.from_dict(entity_model_attack_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


