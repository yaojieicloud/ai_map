# EmbeddedResourceSetUniqueIdentifier Method

| EmbeddedResourceSetUniqueIdentifier Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the unique identifier of this instance. Used to determine equality between instances.

            If two EmbeddedResource objects are serialized with the same unique identifier, only the contents from one of them will 

            be written to the dxp archive.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetUniqueIdentifier( string identifier )
```

##### Parameters
identifierType:SystemStringThe identifier.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)