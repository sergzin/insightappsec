# SwaggerFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | [optional] 
**preferred_content_type** | **str** |  | [optional] 
**json_file_url** | **str** |  | [optional] 
**host_name** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.swagger_file import SwaggerFile

# TODO update the JSON string below
json = "{}"
# create an instance of SwaggerFile from a JSON string
swagger_file_instance = SwaggerFile.from_json(json)
# print the JSON string representation of the object
print(SwaggerFile.to_json())

# convert the object into a dict
swagger_file_dict = swagger_file_instance.to_dict()
# create an instance of SwaggerFile from a dict
swagger_file_from_dict = SwaggerFile.from_dict(swagger_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


