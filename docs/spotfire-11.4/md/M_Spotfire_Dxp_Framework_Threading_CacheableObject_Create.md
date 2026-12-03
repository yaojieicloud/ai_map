# CacheableObjectCreate Method

| CacheableObjectCreate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Factory method for creating a cacheable object.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static CacheableObject Create( Object objectToWrap, int sizeInBytes )
```

##### Parameters
objectToWrapType:SystemObjectThe object to wrap as a cacheable object.sizeInBytesType:SystemInt32The size in bytes.
##### Return Value
Type:[CacheableObject](T_Spotfire_Dxp_Framework_Threading_CacheableObject.md)A cachable object.
## Remarks

---
The caller must guarantee that the object is immutable.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CacheableObject Class](T_Spotfire_Dxp_Framework_Threading_CacheableObject.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)