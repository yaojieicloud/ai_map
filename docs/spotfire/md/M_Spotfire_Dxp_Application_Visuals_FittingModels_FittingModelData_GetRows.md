# FittingModelDataGetRows Method

| FittingModelDataGetRows Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets all rows for the cursors specified invalueCursors.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelData Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelData.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)