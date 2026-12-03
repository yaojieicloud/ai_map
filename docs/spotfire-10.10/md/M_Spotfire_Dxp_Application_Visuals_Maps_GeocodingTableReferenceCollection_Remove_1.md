# GeocodingTableReferenceCollectionRemove Method (LibraryItem)

| GeocodingTableReferenceCollectionRemove Method (LibraryItem) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the specified library item from this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Remove( LibraryItem libraryItem )
```

##### Parameters
libraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item to remove from the collection.
##### Return Value
Type:BooleantrueiflibraryItemwas successfully removed from the collection, otherwisefalse.

            This method also returnsfalseiflibraryItemis not found in the original collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown iflibraryItemisnull. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[GeocodingTableReferenceCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeocodingTableReferenceCollection.md)Remove Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)