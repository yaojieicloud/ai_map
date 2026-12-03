# LibraryItemSignature Class

| LibraryItemSignature Class | Spotfire 15.1 API Reference |
| --- | --- |
Identifies an item in the library. Provides access to the subset of the 

            metadata associated with the item that can be used to find the item in the 

            library.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryItemSignatureNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(5, 0)] [ImmutableAttribute] public sealed class LibraryItemSignature : ISerializable
```

The LibraryItemSignature type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_Library_LibraryItemSignature_Description.md) | Gets the description of this item. |
|   | [Id](P_Spotfire_Dxp_Framework_Library_LibraryItemSignature_Id.md) | Gets the id of this item. This value shall be used in search and other operations to refer to this item. |
|   | [ItemType](P_Spotfire_Dxp_Framework_Library_LibraryItemSignature_ItemType.md) | Returns the type of this item. |
|   | [ParentId](P_Spotfire_Dxp_Framework_Library_LibraryItemSignature_ParentId.md) | Gets the id of the parent item of this this item. The parent item is typically a folder in the library. |
|   | [Path](P_Spotfire_Dxp_Framework_Library_LibraryItemSignature_Path.md) | Gets the path of this item, or null if the path was not retrieved from the library when this item signature was created. |
|   | [Title](P_Spotfire_Dxp_Framework_Library_LibraryItemSignature_Title.md) | Gets the title of this item. |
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
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Framework_Library_LibraryItemSignature_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Remarks

---
Instances of this class are immutable and serializable, making it possible to use them as

            values in the document.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)[Spotfire.Dxp.Framework.LibraryLibraryItemRetrievalOption](T_Spotfire_Dxp_Framework_Library_LibraryItemRetrievalOption.md)[Spotfire.Dxp.Framework.LibraryLibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)