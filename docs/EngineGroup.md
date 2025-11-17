# EngineGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Engine Group | [optional] [readonly] 
**name** | **str** | The name of the Engine Group | 
**description** | **str** | The description of the Engine Group | [optional] 

## Example

```python
from appsecapi.models.engine_group import EngineGroup

# TODO update the JSON string below
json = "{}"
# create an instance of EngineGroup from a JSON string
engine_group_instance = EngineGroup.from_json(json)
# print the JSON string representation of the object
print(EngineGroup.to_json())

# convert the object into a dict
engine_group_dict = engine_group_instance.to_dict()
# create an instance of EngineGroup from a dict
engine_group_from_dict = EngineGroup.from_dict(engine_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


