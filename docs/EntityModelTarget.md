# EntityModelTarget


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Target | [optional] [readonly] 
**domain** | **str** | The fully qualified domain name of the Target | 
**enabled** | **bool** | The enabled property of the Target | [optional] 
**archived** | **bool** | The archived property of the Target | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_target import EntityModelTarget

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelTarget from a JSON string
entity_model_target_instance = EntityModelTarget.from_json(json)
# print the JSON string representation of the object
print(EntityModelTarget.to_json())

# convert the object into a dict
entity_model_target_dict = entity_model_target_instance.to_dict()
# create an instance of EntityModelTarget from a dict
entity_model_target_from_dict = EntityModelTarget.from_dict(entity_model_target_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


