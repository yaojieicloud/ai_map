# GeocodingTableReferenceCollectionRemove Method (DataTable)

| GeocodingTableReferenceCollectionRemove Method (DataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified data table from this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( DataTable dataTable )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table to remove from this collection.
##### Return Value
Type:BooleantrueifdataTablewas successfully removed from this collection, otherwisefalse.

            This method also returnsfalseifdataTableis not found in the original collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifdataTableisnull. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[GeocodingTableReferenceCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeocodingTableReferenceCollection.md)Remove Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)