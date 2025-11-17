# PageEngine


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelEngine]**](EntityModelEngine.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_engine import PageEngine

# TODO update the JSON string below
json = "{}"
# create an instance of PageEngine from a JSON string
page_engine_instance = PageEngine.from_json(json)
# print the JSON string representation of the object
print(PageEngine.to_json())

# convert the object into a dict
page_engine_dict = page_engine_instance.to_dict()
# create an instance of PageEngine from a dict
page_engine_from_dict = PageEngine.from_dict(page_engine_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


