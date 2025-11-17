# EntityModelEngine


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Engine | [optional] [readonly] 
**name** | **str** | The name of the Engine | 
**engine_group** | [**EngineGroup**](EngineGroup.md) |  | [optional] 
**status** | **str** | The status of the Engine | [optional] [readonly] 
**failure_reason** | **str** | The reason the Engine may have failed | [optional] [readonly] 
**latest_version** | **bool** | A read only flag which indicates if the Engine is latest version | [optional] [readonly] 
**upgradeable** | **bool** | A read only flag which indicates if the Engine is capable of upgrading | [optional] [readonly] 
**auto_upgrade** | **bool** | A flag which can be set to mark the Engine for auto upgrade  | 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_engine import EntityModelEngine

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelEngine from a JSON string
entity_model_engine_instance = EntityModelEngine.from_json(json)
# print the JSON string representation of the object
print(EntityModelEngine.to_json())

# convert the object into a dict
entity_model_engine_dict = entity_model_engine_instance.to_dict()
# create an instance of EntityModelEngine from a dict
entity_model_engine_from_dict = EntityModelEngine.from_dict(entity_model_engine_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


