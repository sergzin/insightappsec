# ParameterValueConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parameter_value_list** | [**List[ParameterValue]**](ParameterValue.md) |  | [optional] 

## Example

```python
from appsecapi.models.parameter_value_config import ParameterValueConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ParameterValueConfig from a JSON string
parameter_value_config_instance = ParameterValueConfig.from_json(json)
# print the JSON string representation of the object
print(ParameterValueConfig.to_json())

# convert the object into a dict
parameter_value_config_dict = parameter_value_config_instance.to_dict()
# create an instance of ParameterValueConfig from a dict
parameter_value_config_from_dict = ParameterValueConfig.from_dict(parameter_value_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


