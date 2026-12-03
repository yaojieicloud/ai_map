# LibraryItemPropertyCollection Class

| LibraryItemPropertyCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds a collection of library item properties.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryItemPropertyCollectionNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ImmutableAttribute] public sealed class LibraryItemPropertyCollection : IEnumerable<LibraryItemProperty>, IEnumerable
```

The LibraryItemPropertyCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_Count.md) | Gets the number of properties in this collection. |
|   | [Item](P_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_Item.md) | Gets the property with the specified name. |
|   | [Keywords](P_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_Keywords.md) | Gets the keywords property. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_GetEnumerator.md) | Enumerates the properties in this collection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetProperty](M_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_TryGetProperty.md) | Tries to get the property with the specified name. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_System_Collections_IEnumerable_GetEnumerator.md) | Enumerates the properties in this collection. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)