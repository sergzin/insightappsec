# GraphQlConfigObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | [optional] 
**introspection_schema_file_path** | **str** |  | [optional] 
**graph_ql_endpoint_url** | **str** |  | [optional] 
**verb** | **str** |  | [optional] 
**max_requests** | **int** |  | [optional] 
**query_type** | **str** |  | [optional] 
**host_name** | **str** |  | [optional] 
**introspection_query_url** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.graph_ql_config_object import GraphQlConfigObject

# TODO update the JSON string below
json = "{}"
# create an instance of GraphQlConfigObject from a JSON string
graph_ql_config_object_instance = GraphQlConfigObject.from_json(json)
# print the JSON string representation of the object
print(GraphQlConfigObject.to_json())

# convert the object into a dict
graph_ql_config_object_dict = graph_ql_config_object_instance.to_dict()
# create an instance of GraphQlConfigObject from a dict
graph_ql_config_object_from_dict = GraphQlConfigObject.from_dict(graph_ql_config_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


