# EntityModelEngineGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Engine Group | [optional] [readonly] 
**name** | **str** | The name of the Engine Group | 
**description** | **str** | The description of the Engine Group | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_engine_group import EntityModelEngineGroup

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelEngineGroup from a JSON string
entity_model_engine_group_instance = EntityModelEngineGroup.from_json(json)
# print the JSON string representation of the object
print(EntityModelEngineGroup.to_json())

# convert the object into a dict
entity_model_engine_group_dict = entity_model_engine_group_instance.to_dict()
# create an instance of EntityModelEngineGroup from a dict
entity_model_engine_group_from_dict = EntityModelEngineGroup.from_dict(entity_model_engine_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


