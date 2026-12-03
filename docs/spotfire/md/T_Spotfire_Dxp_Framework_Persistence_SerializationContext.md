# SerializationContext Class

| SerializationContext Class | Spotfire 15.1 API Reference |
| --- | --- |
The context used when a[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)is serialized.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.PersistencePersistenceContextBase](T_Spotfire_Dxp_Framework_Persistence_PersistenceContextBase.md)Spotfire.Dxp.Framework.PersistenceSerializationContextNamespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class SerializationContext : PersistenceContextBase
```

The SerializationContext type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetPersistingVersion](M_Spotfire_Dxp_Framework_Persistence_SerializationContext_GetPersistingVersion.md) | Gets the PersistenceVersionAttribute defining in which version the document is being saved. This method is intended to be called by the GetObjectData method during serialization. When the document is saved in compatibility mode the document graph and all objects in it are serialized twice, first with the intention of saving the latest version and then saving an earlier version that can be opened by an earlier version of Spotfire. An object that needs to adapt its persisted data so that the saved file can be interpreted by an earlier version of the associated class can switch on the value returned by this method. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)