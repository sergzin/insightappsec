# AlfDataFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**dataset** | **str** |  | [optional] 
**content_file** | **str** |  | [optional] 
**content** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.alf_data_file import AlfDataFile

# TODO update the JSON string below
json = "{}"
# create an instance of AlfDataFile from a JSON string
alf_data_file_instance = AlfDataFile.from_json(json)
# print the JSON string representation of the object
print(AlfDataFile.to_json())

# convert the object into a dict
alf_data_file_dict = alf_data_file_instance.to_dict()
# create an instance of AlfDataFile from a dict
alf_data_file_from_dict = AlfDataFile.from_dict(alf_data_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


