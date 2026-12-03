# GeocodingTableReferenceCollectionMove Method

| GeocodingTableReferenceCollectionMove Method | Spotfire 15.1 API Reference |
| --- | --- |
Moves the[GeocodingTableReference](T_Spotfire_Dxp_Application_Visuals_Maps_GeocodingTableReference.md)at the specified index to a new location in the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Move( int fromIndex, int toIndex )
```

##### Parameters
fromIndexType:SystemInt32The zero-based index specifying the location of the item to be moved.toIndexType:SystemInt32The zero-based index specifying the new location of the item.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if one of the indexes is less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[GeocodingTableReferenceCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeocodingTableReferenceCollection.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)