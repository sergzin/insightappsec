# CrawlerInitializationConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**secure** | **bool** |  | [optional] 
**host** | **str** |  | [optional] 
**port** | **int** |  | [optional] 
**version** | **str** |  | [optional] 
**browser_pool_size** | **int** |  | [optional] 
**track_progress** | **bool** |  | [optional] 
**return_request** | **str** |  | [optional] 
**track_request** | **str** |  | [optional] 
**node_js_max_old_space_size** | **int** |  | [optional] 
**browser_idle_timeout_seconds** | **int** |  | [optional] 
**browser_close_after_request_count** | **int** |  | [optional] 

## Example

```python
from appsecapi.models.crawler_initialization_config import CrawlerInitializationConfig

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlerInitializationConfig from a JSON string
crawler_initialization_config_instance = CrawlerInitializationConfig.from_json(json)
# print the JSON string representation of the object
print(CrawlerInitializationConfig.to_json())

# convert the object into a dict
crawler_initialization_config_dict = crawler_initialization_config_instance.to_dict()
# create an instance of CrawlerInitializationConfig from a dict
crawler_initialization_config_from_dict = CrawlerInitializationConfig.from_dict(crawler_initialization_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


