# DataSourceConnection Class

| DataSourceConnection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents an open connection to a data source.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataSourceConnectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataSourceConnection : IDisposable
```

The DataSourceConnection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataSourceConnection](M_Spotfire_Dxp_Data_DataSourceConnection__ctor.md) | Initializes a new instance of the DataSourceConnection class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ConnectedUserName](P_Spotfire_Dxp_Data_DataSourceConnection_ConnectedUserName.md) | Gets or sets the name of the connected user. |
|   | [DataSource](P_Spotfire_Dxp_Data_DataSourceConnection_DataSource.md) | Gets the data source. |
|   | [DocumentTitle](P_Spotfire_Dxp_Data_DataSourceConnection_DocumentTitle.md) | Gets a document title for the data returned from this data source with the current configuration. |
|   | [HasUserDependentData](P_Spotfire_Dxp_Data_DataSourceConnection_HasUserDependentData.md) | Gets or sets a value indicating whether the data depends on the current user or not. |
|   | [IsLinkable](P_Spotfire_Dxp_Data_DataSourceConnection_IsLinkable.md) | Gets a value indicating whether this instance supports linked data mode. |
|   | [ServiceProvider](P_Spotfire_Dxp_Data_DataSourceConnection_ServiceProvider.md) | Gets access to services. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_DataSourceConnection_Close.md) | Synonym for Dispose. |
|   | [CreateConnection2(DataSource, QueryExecutor2, IServiceProvider)](M_Spotfire_Dxp_Data_DataSourceConnection_CreateConnection2.md) | Creates a default DataSourceConnection instance. |
|   | [CreateConnection2(DataSource, QueryExecutor2, IServiceProvider, IEnumerableObject)](M_Spotfire_Dxp_Data_DataSourceConnection_CreateConnection2_1.md) | Creates a default DataSourceConnection instance. |
|   | [Dispose](M_Spotfire_Dxp_Data_DataSourceConnection_Dispose.md) | Disposes of the connection. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Data_DataSourceConnection_Dispose_1.md) | Disposes of the connection. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteQuery2](M_Spotfire_Dxp_Data_DataSourceConnection_ExecuteQuery2.md) | Executes the query with the current data source settings and returns the resulting DataRowReader. |
|   | [ExecuteQueryCore2](M_Spotfire_Dxp_Data_DataSourceConnection_ExecuteQueryCore2.md) | Executes the query with the current data source settings and returns the resulting DataRowReader. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPromptModels](M_Spotfire_Dxp_Data_DataSourceConnection_GetPromptModels.md) | Get an enumeration of the prompt models that should be used for prompting. |
|   | [GetPromptModelsCore](M_Spotfire_Dxp_Data_DataSourceConnection_GetPromptModelsCore.md) | This method is used to provide the prompt models that should be used for the data source. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)