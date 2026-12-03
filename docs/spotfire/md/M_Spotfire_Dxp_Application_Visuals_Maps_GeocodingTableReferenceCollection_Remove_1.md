# GeocodingTableReferenceCollectionRemove Method (LibraryItem)

| GeocodingTableReferenceCollectionRemove Method (LibraryItem) | Spotfire 15.1 API Reference |
| --- | --- |
Removes the specified library item from this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[GeocodingTableReferenceCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeocodingTableReferenceCollection.md)Remove Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)