# DataSourceConnectWithDelayedPrompting Method

| DataSourceConnectWithDelayedPrompting Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md), using the specifiedserviceProviderand the settings in this data source instance. If needed, and allowed by the current prompt mode,

            the user may be prompted for additional settings.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataSource Class](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)