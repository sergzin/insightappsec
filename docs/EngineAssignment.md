# EngineAssignment

The engine assignment that the Scan should use

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of engine assignment | [optional] 
**id** | **str** | The ID of the assignment | [optional] 
**environment** | **str** | The environment of the assignment | 

## Example

```python
from appsecapi.models.engine_assignment import EngineAssignment

# TODO update the JSON string below
json = "{}"
# create an instance of EngineAssignment from a JSON string
engine_assignment_instance = EngineAssignment.from_json(json)
# print the JSON string representation of the object
print(EngineAssignment.to_json())

# convert the object into a dict
engine_assignment_dict = engine_assignment_instance.to_dict()
# create an instance of EngineAssignment from a dict
engine_assignment_from_dict = EngineAssignment.from_dict(engine_assignment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


