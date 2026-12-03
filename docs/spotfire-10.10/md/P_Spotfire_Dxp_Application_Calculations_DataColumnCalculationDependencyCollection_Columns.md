# DataColumnCalculationDependencyCollectionColumns Property

| DataColumnCalculationDependencyCollectionColumns Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)objects that this dependency represents.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ReadOnlyCollection<DataColumn> Columns { get; }
```

##### Property Value
Type:ReadOnlyCollection[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)
## Remarks

---
Note that these are the existing dependencies. A dependency might be added and be reported here but is subsequently deleted 

            by the user in which case it will not show up here.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCalculationDependencyCollection Class](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)