# DataColumnCalculationDependencyCollectionDataTable Property

| DataColumnCalculationDependencyCollectionDataTable Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The datatable in which the columns represented by this dependency resides. Will return a value even if all the columns

            in the table are deleted and is thus preferable to asking the columns for their ancestor table. Returns null if the datatable

            no longer exists.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCalculationDependencyCollection Class](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)