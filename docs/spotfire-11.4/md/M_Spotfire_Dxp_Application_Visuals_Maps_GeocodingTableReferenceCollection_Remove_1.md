# GeocodingTableReferenceCollectionRemove Method (LibraryItem)

| GeocodingTableReferenceCollectionRemove Method (LibraryItem) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified library item from this collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[GeocodingTableReferenceCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeocodingTableReferenceCollection.md)Remove Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)