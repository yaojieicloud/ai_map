# EmbeddedResource Constructor (String, String)

| EmbeddedResource Constructor (String, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)class.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)EmbeddedResource Overload[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)