# FittingModelDataGetRows Method

| FittingModelDataGetRows Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets all rows for the cursors specified invalueCursors.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelData Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelData.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)