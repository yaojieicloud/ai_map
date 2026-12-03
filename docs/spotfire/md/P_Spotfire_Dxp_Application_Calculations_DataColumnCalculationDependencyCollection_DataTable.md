# DataColumnCalculationDependencyCollectionDataTable Property

| DataColumnCalculationDependencyCollectionDataTable Property | Spotfire 15.1 API Reference |
| --- | --- |
The datatable in which the columns represented by this dependency resides. Will return a value even if all the columns

            in the table are deleted and is thus preferable to asking the columns for their ancestor table. Returns null if the datatable

            no longer exists.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataTable DataTable { get; }
```

##### Property Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCalculationDependencyCollection Class](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)