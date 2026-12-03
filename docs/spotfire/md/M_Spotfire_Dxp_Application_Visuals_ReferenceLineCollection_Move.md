# ReferenceLineCollectionMove Method

| ReferenceLineCollectionMove Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Moves the item at the specified index to a new location in the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use FittingModels instead.")] public void Move( int oldIndex, int newIndex )
```

##### Parameters
oldIndexType:SystemInt32The zero-based index specifying the location of the item to be moved.newIndexType:SystemInt32The zero-based index specifying the new location of the item.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | One of the indexes is less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[ReferenceLineCollection Class](T_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)