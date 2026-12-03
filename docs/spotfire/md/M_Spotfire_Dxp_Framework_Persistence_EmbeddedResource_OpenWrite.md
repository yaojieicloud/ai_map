# EmbeddedResourceOpenWrite Method

| EmbeddedResourceOpenWrite Method | Spotfire 15.1 API Reference |
| --- | --- |
Opens a stream to this[EmbeddedResource](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)for writing.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)