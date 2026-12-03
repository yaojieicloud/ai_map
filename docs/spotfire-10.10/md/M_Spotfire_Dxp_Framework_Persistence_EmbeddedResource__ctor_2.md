# EmbeddedResource Constructor (String, String)

| EmbeddedResource Constructor (String, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)class.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)EmbeddedResource Overload[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)