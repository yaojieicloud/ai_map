# EmbeddedResourceOpenWrite Method

| EmbeddedResourceOpenWrite Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Opens a stream to this[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)for writing.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)