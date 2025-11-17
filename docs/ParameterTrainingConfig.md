# ParameterTrainingConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**form_population** | **str** |  | [optional] 
**training_parameter_list** | [**List[TrainingParameter]**](TrainingParameter.md) |  | [optional] 

## Example

```python
from appsecapi.models.parameter_training_config import ParameterTrainingConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ParameterTrainingConfig from a JSON string
parameter_training_config_instance = ParameterTrainingConfig.from_json(json)
# print the JSON string representation of the object
print(ParameterTrainingConfig.to_json())

# convert the object into a dict
parameter_training_config_dict = parameter_training_config_instance.to_dict()
# create an instance of ParameterTrainingConfig from a dict
parameter_training_config_from_dict = ParameterTrainingConfig.from_dict(parameter_training_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


