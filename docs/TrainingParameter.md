# TrainingParameter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pattern_name** | **str** |  | [optional] 
**types** | **str** |  | [optional] 
**language** | **str** |  | [optional] 
**match** | **str** |  | [optional] 
**value** | **str** |  | [optional] 
**value_match** | **str** |  | [optional] 
**match_criteria** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.training_parameter import TrainingParameter

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingParameter from a JSON string
training_parameter_instance = TrainingParameter.from_json(json)
# print the JSON string representation of the object
print(TrainingParameter.to_json())

# convert the object into a dict
training_parameter_dict = training_parameter_instance.to_dict()
# create an instance of TrainingParameter from a dict
training_parameter_from_dict = TrainingParameter.from_dict(training_parameter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


