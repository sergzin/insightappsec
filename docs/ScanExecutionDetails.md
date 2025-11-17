# ScanExecutionDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**logged_in** | **bool** | A flag which indicates if the Scan is using authentication during the Scan | [optional] [readonly] 
**links_in_queue** | **int** | The number of links in the crawling queue | [optional] [readonly] 
**links_crawled** | **int** | The number of links already crawled | [optional] [readonly] 
**attacks_in_queue** | **int** | The number of links in the attacking queue | [optional] [readonly] 
**attacked** | **int** | The number of attacks already performed | [optional] [readonly] 
**vulnerable** | **int** | The number of potential findings | [optional] [readonly] 
**requests** | **int** | The number of HTTP requests which have been executed | [optional] [readonly] 
**failed_requests** | **int** | The number of failed HTTP requests | [optional] [readonly] 
**network_speed** | **int** | A throughput indicator | [optional] [readonly] 
**drip_delay** | **int** | The current delay between HTTP requests | [optional] [readonly] 

## Example

```python
from appsecapi.models.scan_execution_details import ScanExecutionDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ScanExecutionDetails from a JSON string
scan_execution_details_instance = ScanExecutionDetails.from_json(json)
# print the JSON string representation of the object
print(ScanExecutionDetails.to_json())

# convert the object into a dict
scan_execution_details_dict = scan_execution_details_instance.to_dict()
# create an instance of ScanExecutionDetails from a dict
scan_execution_details_from_dict = ScanExecutionDetails.from_dict(scan_execution_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


