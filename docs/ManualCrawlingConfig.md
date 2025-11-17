# ManualCrawlingConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**traffic_file_list** | [**List[TrafficFile]**](TrafficFile.md) |  | [optional] 

## Example

```python
from appsecapi.models.manual_crawling_config import ManualCrawlingConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ManualCrawlingConfig from a JSON string
manual_crawling_config_instance = ManualCrawlingConfig.from_json(json)
# print the JSON string representation of the object
print(ManualCrawlingConfig.to_json())

# convert the object into a dict
manual_crawling_config_dict = manual_crawling_config_instance.to_dict()
# create an instance of ManualCrawlingConfig from a dict
manual_crawling_config_from_dict = ManualCrawlingConfig.from_dict(manual_crawling_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


