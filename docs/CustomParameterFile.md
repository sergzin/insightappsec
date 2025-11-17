# CustomParameterFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**file_name** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.custom_parameter_file import CustomParameterFile

# TODO update the JSON string below
json = "{}"
# create an instance of CustomParameterFile from a JSON string
custom_parameter_file_instance = CustomParameterFile.from_json(json)
# print the JSON string representation of the object
print(CustomParameterFile.to_json())

# convert the object into a dict
custom_parameter_file_dict = custom_parameter_file_instance.to_dict()
# create an instance of CustomParameterFile from a dict
custom_parameter_file_from_dict = CustomParameterFile.from_dict(custom_parameter_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


