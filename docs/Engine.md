# Engine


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

## Example

```python
from appsecapi.models.engine import Engine

# TODO update the JSON string below
json = "{}"
# create an instance of Engine from a JSON string
engine_instance = Engine.from_json(json)
# print the JSON string representation of the object
print(Engine.to_json())

# convert the object into a dict
engine_dict = engine_instance.to_dict()
# create an instance of Engine from a dict
engine_from_dict = Engine.from_dict(engine_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


