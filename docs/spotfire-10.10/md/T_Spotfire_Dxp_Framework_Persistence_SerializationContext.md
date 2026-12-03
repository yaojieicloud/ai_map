# SerializationContext Class

| SerializationContext Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The context used when a[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)is serialized.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.PersistencePersistenceContextBase](T_Spotfire_Dxp_Framework_Persistence_PersistenceContextBase.md)Spotfire.Dxp.Framework.PersistenceSerializationContextNamespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPersistingVersion](M_Spotfire_Dxp_Framework_Persistence_SerializationContext_GetPersistingVersion.md) | Gets the PersistenceVersionAttribute defining in which version the document is being saved. This method is intended to be called by the GetObjectData method during serialization. When the document is saved in compatibility mode the document graph and all objects in it are serialized twice, first with the intention of saving the latest version and then saving an earlier version that can be opened by an earlier version of TIBCO Spotfire. An object that needs to adapt its persisted data so that the saved file can be interpreted by an earlier version of the associated class can switch on the value returned by this method. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)