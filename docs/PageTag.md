# PageTag


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelTag]**](EntityModelTag.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_tag import PageTag

# TODO update the JSON string below
json = "{}"
# create an instance of PageTag from a JSON string
page_tag_instance = PageTag.from_json(json)
# print the JSON string representation of the object
print(PageTag.to_json())

# convert the object into a dict
page_tag_dict = page_tag_instance.to_dict()
# create an instance of PageTag from a dict
page_tag_from_dict = PageTag.from_dict(page_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


