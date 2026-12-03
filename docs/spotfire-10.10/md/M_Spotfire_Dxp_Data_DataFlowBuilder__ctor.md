# DataFlowBuilder Constructor

| DataFlowBuilder Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[DataFlowBuilder](T_Spotfire_Dxp_Data_DataFlowBuilder.md)class.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)