# DataSourceConnectCore Method

| DataSourceConnectCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a[DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md), using the specifiedserviceProviderand the settings in this data source instance. If needed, and allowed by the current prompt mode,

            the user may be prompted for additional settings.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract DataSourceConnection ConnectCore( IServiceProvider serviceProvider, DataSourcePromptMode promptMode )
```

##### Parameters
serviceProviderType:SystemIServiceProviderThe service provider.promptModeType:[Spotfire.Dxp.DataDataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md)The prompt mode.
##### Return Value
Type:[DataSourceConnection](T_Spotfire_Dxp_Data_DataSourceConnection.md)A newDataSourceConnectioninstance.
## Remarks

---
This method is called byConnect(IServiceProvider, DataSourcePromptMode, Boolean, DataLoadSettings), and may update the internal state of this data source object.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSource Class](T_Spotfire_Dxp_Data_DataSource.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)