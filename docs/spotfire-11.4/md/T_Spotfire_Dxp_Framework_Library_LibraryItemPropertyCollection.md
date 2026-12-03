# LibraryItemPropertyCollection Class

| LibraryItemPropertyCollection Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Holds a collection of library item properties.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryItemPropertyCollectionNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection_GetEnumerator.md) | Enumerates the properties in this collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)