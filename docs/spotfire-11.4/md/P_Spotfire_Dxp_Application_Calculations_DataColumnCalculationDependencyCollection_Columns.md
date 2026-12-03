# DataColumnCalculationDependencyCollectionColumns Property

| DataColumnCalculationDependencyCollectionColumns Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)objects that this dependency represents.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCalculationDependencyCollection Class](T_Spotfire_Dxp_Application_Calculations_DataColumnCalculationDependencyCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)