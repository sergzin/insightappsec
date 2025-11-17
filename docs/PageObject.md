# PageObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | **List[object]** |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_object import PageObject

# TODO update the JSON string below
json = "{}"
# create an instance of PageObject from a JSON string
page_object_instance = PageObject.from_json(json)
# print the JSON string representation of the object
print(PageObject.to_json())

# convert the object into a dict
page_object_dict = page_object_instance.to_dict()
# create an instance of PageObject from a dict
page_object_from_dict = PageObject.from_dict(page_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


