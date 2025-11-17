# XmlContentType


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.xml_content_type import XmlContentType

# TODO update the JSON string below
json = "{}"
# create an instance of XmlContentType from a JSON string
xml_content_type_instance = XmlContentType.from_json(json)
# print the JSON string representation of the object
print(XmlContentType.to_json())

# convert the object into a dict
xml_content_type_dict = xml_content_type_instance.to_dict()
# create an instance of XmlContentType from a dict
xml_content_type_from_dict = XmlContentType.from_dict(xml_content_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


