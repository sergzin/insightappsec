# EntityModelFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the File | [optional] [readonly] 
**name** | **str** | The name of the File | 
**description** | **str** | The description of the File | [optional] 
**type** | **str** | The File Type of the File | 
**locked** | **bool** | The Locked property of the File | 
**owner** | [**ReadOnlyIdResource**](ReadOnlyIdResource.md) |  | [optional] 
**content_available** | **bool** | If the File Content has been uploaded | [optional] [readonly] 
**last_updated_by_user** | [**ReadOnlyIdResource**](ReadOnlyIdResource.md) |  | [optional] 
**last_updated** | **str** | The time when the File was last updated | [optional] [readonly] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_file import EntityModelFile

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelFile from a JSON string
entity_model_file_instance = EntityModelFile.from_json(json)
# print the JSON string representation of the object
print(EntityModelFile.to_json())

# convert the object into a dict
entity_model_file_dict = entity_model_file_instance.to_dict()
# create an instance of EntityModelFile from a dict
entity_model_file_from_dict = EntityModelFile.from_dict(entity_model_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


