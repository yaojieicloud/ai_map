# DataSourceConnectWithDelayedPrompting Method

| DataSourceConnectWithDelayedPrompting Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a[DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md), using the specifiedserviceProviderand the settings in this data source instance. If needed, and allowed by the current prompt mode,

            the user may be prompted for additional settings.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataSourceConnection ConnectWithDelayedPrompting( IServiceProvider serviceProvider, DataSourcePromptMode promptMode )
```

##### Parameters
serviceProviderType:SystemIServiceProviderThe service provider.promptModeType:[Spotfire.Dxp.DataDataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md)The prompt mode.
##### Return Value
Type:[DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md)A newDataSourceConnectioninstance.
## Remarks

---
The caller of this method MUST retrieve the prompt models using the GetPromptModels() call on the connection

            and iterate over the entire collection of prompt models before the query is executed.
The internal state of this data source object is not changed by this call. The returned connection will include a cloned and updated copy of this data source.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataSource Class](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)