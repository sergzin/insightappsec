# FrameworksCrawlConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enable_frameworks_crawling** | **bool** |  | [optional] 
**react_js_detection_regex** | **str** |  | [optional] 
**framework_config_list** | [**List[FrameworkConfig]**](FrameworkConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.frameworks_crawl_config import FrameworksCrawlConfig

# TODO update the JSON string below
json = "{}"
# create an instance of FrameworksCrawlConfig from a JSON string
frameworks_crawl_config_instance = FrameworksCrawlConfig.from_json(json)
# print the JSON string representation of the object
print(FrameworksCrawlConfig.to_json())

# convert the object into a dict
frameworks_crawl_config_dict = frameworks_crawl_config_instance.to_dict()
# create an instance of FrameworksCrawlConfig from a dict
frameworks_crawl_config_from_dict = FrameworksCrawlConfig.from_dict(frameworks_crawl_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


