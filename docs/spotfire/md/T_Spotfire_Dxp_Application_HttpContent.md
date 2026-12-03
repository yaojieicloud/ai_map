# HttpContent Class

| HttpContent Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents content that can be served by a web server via HTTP.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationHttpContentNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class HttpContent : IDisposable
```

The HttpContent type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [HttpContent(Image)](M_Spotfire_Dxp_Application_HttpContent__ctor.md) | Obsolete.Initializes a new instance of the HttpContent class. |
|   | [HttpContent(String, Byte)](M_Spotfire_Dxp_Application_HttpContent__ctor_1.md) | Initializes a new instance of the HttpContent class. |
|   | [HttpContent(String, String)](M_Spotfire_Dxp_Application_HttpContent__ctor_2.md) | Initializes a new instance of the HttpContent class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ContentType](P_Spotfire_Dxp_Application_HttpContent_ContentType.md) | Gets the content mime type. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetBuffer](M_Spotfire_Dxp_Application_HttpContent_GetBuffer.md) | Gets the content bytes. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IDisposableDispose](M_Spotfire_Dxp_Application_HttpContent_System_IDisposable_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)