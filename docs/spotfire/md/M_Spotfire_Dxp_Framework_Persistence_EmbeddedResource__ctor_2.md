# EmbeddedResource Constructor (String, String)

| EmbeddedResource Constructor (String, String) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)class.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public EmbeddedResource( string name, string uniqueIdentifier )
```

##### Parameters
nameType:SystemStringThe name of the resource.uniqueIdentifierType:SystemStringA string that uniquely identifies this embedded resource. 
            If two EmbeddedResource objects are serialized with the same uniqueIdentifier, only the contents from one of them will 
            be written to the dxp archive.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)EmbeddedResource Overload[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)