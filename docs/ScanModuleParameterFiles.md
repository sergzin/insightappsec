# ScanModuleParameterFiles


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**module_id** | **float** |  | [optional] 
**custom_parameter_file_list** | [**List[CustomParameterFile]**](CustomParameterFile.md) |  | [optional] 

## Example

```python
from appsecapi.models.scan_module_parameter_files import ScanModuleParameterFiles

# TODO update the JSON string below
json = "{}"
# create an instance of ScanModuleParameterFiles from a JSON string
scan_module_parameter_files_instance = ScanModuleParameterFiles.from_json(json)
# print the JSON string representation of the object
print(ScanModuleParameterFiles.to_json())

# convert the object into a dict
scan_module_parameter_files_dict = scan_module_parameter_files_instance.to_dict()
# create an instance of ScanModuleParameterFiles from a dict
scan_module_parameter_files_from_dict = ScanModuleParameterFiles.from_dict(scan_module_parameter_files_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


