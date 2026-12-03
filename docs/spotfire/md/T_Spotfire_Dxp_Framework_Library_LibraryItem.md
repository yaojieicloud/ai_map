# LibraryItem Class

| LibraryItem Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an item in the library.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryItemNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ImmutableAttribute] [NotPersistedAttribute] public sealed class LibraryItem
```

The LibraryItem type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ContentSize](P_Spotfire_Dxp_Framework_Library_LibraryItem_ContentSize.md) | Gets the content size in bytes of this item. |
|   | [Created](P_Spotfire_Dxp_Framework_Library_LibraryItem_Created.md) | Gets a DateTime describing when this item was created in the library. |
|   | [Description](P_Spotfire_Dxp_Framework_Library_LibraryItem_Description.md) | Gets the description of this item. |
|   | [HasBeenAccessed](P_Spotfire_Dxp_Framework_Library_LibraryItem_HasBeenAccessed.md) | Returns true if the contents of this item has been accessed since it was created. |
|   | [Id](P_Spotfire_Dxp_Framework_Library_LibraryItem_Id.md) | Gets the id of this item. This value shall be used in search and other operations to refer to this item. |
|   | [ItemType](P_Spotfire_Dxp_Framework_Library_LibraryItem_ItemType.md) | Returns the type of this item. |
|   | [LastAccess](P_Spotfire_Dxp_Framework_Library_LibraryItem_LastAccess.md) | Gets a DateTime describing when the contents of this item was last accessed in the library. If this item has never been accessed, DateTime.MinValue is returned. |
|   | [LastModified](P_Spotfire_Dxp_Framework_Library_LibraryItem_LastModified.md) | Gets a DateTime describing when the last modification of this item was made in the library. |
|   | [ParentId](P_Spotfire_Dxp_Framework_Library_LibraryItem_ParentId.md) | Gets the id of the parent item of this this item. The parent item is typically a folder in the library. |
|   | [Path](P_Spotfire_Dxp_Framework_Library_LibraryItem_Path.md) | Gets the path of this item, or null if the path was not retrieved from the library when this item was created. |
|   | [Properties](P_Spotfire_Dxp_Framework_Library_LibraryItem_Properties.md) | Gets the properties of this item, or null if the properties was not retrieved from the library when this item was created. |
|   | [Signature](P_Spotfire_Dxp_Framework_Library_LibraryItem_Signature.md) | Gets the signature of this item. |
|   | [Title](P_Spotfire_Dxp_Framework_Library_LibraryItem_Title.md) | Gets the title of this item. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)