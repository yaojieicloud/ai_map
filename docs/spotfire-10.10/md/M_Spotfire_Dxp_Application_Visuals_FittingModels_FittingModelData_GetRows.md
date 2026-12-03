# FittingModelDataGetRows Method

| FittingModelDataGetRows Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets all rows for the cursors specified invalueCursors.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IEnumerable<DataRow> GetRows( params DataValueCursor[] valueCursors )
```

##### Parameters
valueCursorsType:[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)Specifies what cursors

            ([CreateXCursor](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelData_CreateXCursor.md)and[CreateYCursor](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelData_CreateYCursor.md))

            to include in the enumeration, that are used to

            access the individual data values for each row.
##### Return Value
Type:IEnumerable[DataRow](T_Spotfire_Dxp_Data_DataRow.md)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelData Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelData.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)