package eulerstream_test

import (
	"net/http"
	"reflect"
	"strings"
	"testing"

	eulerstream "github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler"
)

func TestNewEulerStreamClient_NoOptions(t *testing.T) {
	client := eulerstream.NewEulerStreamClient()
	if client == nil {
		t.Fatal("expected non-nil client, got nil")
	}
}

func TestNewEulerStreamClient_WithAPIKey(t *testing.T) {
	client := eulerstream.NewEulerStreamClient(eulerstream.WithAPIKey("test-key"))
	if client == nil {
		t.Fatal("expected non-nil client, got nil")
	}
}

func TestNewEulerStreamClient_WithHTTPClient(t *testing.T) {
	custom := &http.Client{}
	client := eulerstream.NewEulerStreamClient(eulerstream.WithHTTPClient(custom))
	if client == nil {
		t.Fatal("expected non-nil client, got nil")
	}
}

func TestNewEulerStreamClient_WithMultipleOptions(t *testing.T) {
	client := eulerstream.NewEulerStreamClient(
		eulerstream.WithAPIKey("test-key"),
		eulerstream.WithHTTPClient(&http.Client{}),
		eulerstream.WithServerIndex(0),
	)
	if client == nil {
		t.Fatal("expected non-nil client, got nil")
	}
}

func TestWithServerURL_ReplacesTheServer(t *testing.T) {
	client := eulerstream.NewEulerStreamClient(eulerstream.WithServerURL("https://custom.example.com"))
	url, err := client.Raw.GetConfig().ServerURL(0, nil)
	if err != nil || url != "https://custom.example.com" {
		t.Fatalf("expected the custom server URL, got %q (%v)", url, err)
	}
}

func TestWithServerIndex_SelectsTheServer(t *testing.T) {
	expected, err := eulerstream.NewEulerStreamClient().Raw.GetConfig().ServerURL(1, nil)
	if err != nil {
		t.Fatal(err)
	}
	client := eulerstream.NewEulerStreamClient(eulerstream.WithServerIndex(1))
	url, err := client.Raw.GetConfig().ServerURL(0, nil)
	if err != nil || url != expected {
		t.Fatalf("expected %q, got %q (%v)", expected, url, err)
	}
}

func TestNewEulerStreamClient_RawClientAccessible(t *testing.T) {
	client := eulerstream.NewEulerStreamClient()
	if client.Raw == nil {
		t.Fatal("expected Raw (*eulerapi.APIClient) to be non-nil")
	}
}

// The API service fields are discovered dynamically via reflection: any struct
// field whose type is a *eulerapi.*APIService is an API group exposed by the
// client. Discovering them this way (instead of hardcoding Accounts/Webcast/
// Premium/...) keeps this test in sync with the OpenAPI spec when API groups are
// added, renamed, or removed.
func TestNewEulerStreamClient_AllServiceFieldsNonNil(t *testing.T) {
	client := eulerstream.NewEulerStreamClient()

	v := reflect.ValueOf(client).Elem()
	tp := v.Type()
	found := 0
	for i := 0; i < tp.NumField(); i++ {
		field := tp.Field(i)
		if !strings.HasSuffix(field.Type.String(), "APIService") {
			continue
		}
		found++
		if v.Field(i).IsNil() {
			t.Errorf("expected service field %s to be non-nil", field.Name)
		}
	}

	if found == 0 {
		t.Fatal("expected at least one API service field on the client")
	}
}
