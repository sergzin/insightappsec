# CrawlerMonitoringConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_poll_period_seconds** | **int** |  | [optional] 
**client_inactivity_timeout_seconds** | **int** |  | [optional] 
**service_poll_period_seconds** | **int** |  | [optional] 
**service_termination_timeout_milliseconds** | **int** |  | [optional] 
**service_consecutive_error_limit** | **int** |  | [optional] 
**resources_poll_period_seconds** | **int** |  | [optional] 
**service_recovery_attempt_limit** | **int** |  | [optional] 

## Example

```python
from appsecapi.models.crawler_monitoring_config import CrawlerMonitoringConfig

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlerMonitoringConfig from a JSON string
crawler_monitoring_config_instance = CrawlerMonitoringConfig.from_json(json)
# print the JSON string representation of the object
print(CrawlerMonitoringConfig.to_json())

# convert the object into a dict
crawler_monitoring_config_dict = crawler_monitoring_config_instance.to_dict()
# create an instance of CrawlerMonitoringConfig from a dict
crawler_monitoring_config_from_dict = CrawlerMonitoringConfig.from_dict(crawler_monitoring_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


