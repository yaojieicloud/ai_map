# DataFlowBuilder Constructor

| DataFlowBuilder Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[DataFlowBuilder](T_Spotfire_Dxp_Data_DataFlowBuilder.md)class.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataFlowBuilder( DataSource dataSource, ImportContext importContext )
```

##### Parameters
dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The[DataSource](T_Spotfire_Dxp_Data_DataSource.md)that defines the starting point of the flow.importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thedataSourceis null. |
| ArgumentNullException | Thrown if theimportContextis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)