# PageApp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelApp]**](EntityModelApp.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_app import PageApp

# TODO update the JSON string below
json = "{}"
# create an instance of PageApp from a JSON string
page_app_instance = PageApp.from_json(json)
# print the JSON string representation of the object
print(PageApp.to_json())

# convert the object into a dict
page_app_dict = page_app_instance.to_dict()
# create an instance of PageApp from a dict
page_app_from_dict = PageApp.from_dict(page_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


