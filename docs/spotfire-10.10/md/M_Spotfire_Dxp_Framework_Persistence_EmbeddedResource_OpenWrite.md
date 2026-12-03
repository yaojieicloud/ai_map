# EmbeddedResourceOpenWrite Method

| EmbeddedResourceOpenWrite Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Opens a stream to this[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)for writing.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Stream OpenWrite()
```

##### Return Value
Type:StreamA writableStream.
## Remarks

---
Data written to an[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)will be stored in 

            the DXP file if the[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)is serialized by a[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)in the document.
When the document is loaded from a DXP file, any serialized EmbeddedResources can be deserialized as any other object and their content can be accessed by calling the OpenRead method.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)