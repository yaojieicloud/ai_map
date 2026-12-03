# WorkItemSetImmutableResult Method

| WorkItemSetImmutableResult Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the immutable result.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetImmutableResult( Object result )
```

##### Parameters
resultType:SystemObjectThe result.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if called twice. |
| ArgumentException | Thrown if the result cannot get cached. |

## Remarks

---
If the result is a cacheable object, the immutable result property

            will return the wrapped object.

            Allowed result values are:
- null
- string
- int
- uint
- short
- ushort
- byte
- DateTime
- TimeSpan
- double
- float
- decimal
- long
- bool
- CacheableObject

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)