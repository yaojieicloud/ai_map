# DataFlowBuilder Constructor

| DataFlowBuilder Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[DataFlowBuilder](T_Spotfire_Dxp_Data_DataFlowBuilder.md)class.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataFlowBuilder( DataSource dataSource, ImportContext importContext )
```

##### Parameters
dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)TheDataSourcethat defines the starting point of the flow.importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thedataSourceis null. |
| ArgumentNullException | Thrown if theimportContextis null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)