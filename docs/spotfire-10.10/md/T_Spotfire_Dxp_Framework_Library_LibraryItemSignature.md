# LibraryItemSignature Class

| LibraryItemSignature Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Identifies an item in the library. Provides access to the subset of the 

            metadata associated with the item that can be used to find the item in the 

            library.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryItemSignatureNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)[Spotfire.Dxp.Framework.LibraryLibraryItemRetrievalOption](T_Spotfire_Dxp_Framework_Library_LibraryItemRetrievalOption.md)[Spotfire.Dxp.Framework.LibraryLibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)